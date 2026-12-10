# Diff Analysis: requirement-spec Comparison

## Metadata

- Generated: 2026-12-10 (date from the session context; clock time not available)
- Variants compared: 3 (`blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`)
- Shared source: `../seed-brief.md`. Binding decisions and acceptance criteria: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/issue-summary.md`
- Total differences found: 79
- Categories: structural (11), content (33), contradictions (14), unique (21)
- Shared assumptions: 9 points where all three agree (A-001 to A-009), resting on 26 preconditions: 19 STATED, 6 UNSTATED (all 6 promoted as [SHARED-ASSUMPTION]), 1 CONTRADICTED
- Level tags:
  - L3: state, guards, boundaries, invariants, concurrency, validation rules or transitions.
  - L2: architecture, components, interfaces, dependencies or organisation.
  - L1: naming, formatting or wording.
- Code read on 2026-12-10 to settle contradictions:
  - `src/superclaude/cli/observe/export.py:96-125,167-189`
  - `src/superclaude/cli/observe/view.py:1154-1172`
  - `src/superclaude/cli/observe/commands.py:259-285,415-427,505-514`
  - `src/superclaude/cli/observe/adapter.py:29-32`
  - `src/superclaude/cli/observe/questions.py:1-25`
  - `src/superclaude/cli/sweep/report.py:1-20,435-456`
  - `.dev/tasks/done/TASK-WF-release2OfTheOrc-20261111-203306/artifacts/t17-sample.md`
  - `.dev/issues/706/v8-runtime-check.md`

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity | Level |
|---|------|-----------|-----------|-----------|----------|-------|
| S-001 | Front matter and persona | YAML front matter (spec, issue, persona "architect", code base SHA, codegraph note) | Two header lines naming the persona "refactorer" and the base SHA | No front matter and no persona; a prose line says no live command was run | Low | L1 |
| S-002 | Where the verified facts live | Fact table K-1 to K-24 with file:line at the start, plus two "Correction" paragraphs | Fact table at the end (section 11), plus a numbered UNVERIFIED list U1 to U11 | Reference list S1 to S22 at the start, with absolute paths and line spans | Medium | L2 |
| S-003 | How the open questions are settled | Table OQ 1 to 6 (decision, reason) in section 4 | Table OQ-1 to OQ-6 (answer, reason) in section 2 | Prose subsections D1 to D6, each ending in a "Reason" line | Low | L1 |
| S-004 | Granularity of the functional requirements | 23 FRs in six themed groups, each tagged with its actor (O, A or O/A) | 15 FRs, one per heading, with no actor tag | 9 FRs, each with a "Maps to" line and its own "Acceptance" line | Medium | L2 |
| S-005 | Non-functional requirements | 7 NFRs as bullets | 9 NFRs in a table with a "Maps to" column | 4 NFRs as subsections, each with its own acceptance line | Low | L2 |
| S-006 | Acceptance checks | Section 8: one table row per REQ (check, pass condition) | Section 7: one table row per FR and NFR (check, pass when, maps to) | An acceptance line in each FR, plus a final gate table per parent criterion | Medium | L2 |
| S-007 | Map of what is committed and what is posted | Section 7 table with a third column, "Never kept" | Section 6 table (committed, posted) | Section 6 prose plus the gate table; no table per artifact | Low | L2 |
| S-008 | Evidence model | Section 3 "Architecture": four parts (instruments, test Run, evidence store, publishing) with data flowing one way | Section 3 "Evidence model": three classes, E1 to E3, with explicit counting rules | No separate section; the counting rules sit inside FR-002 | Medium | L2 |
| S-009 | Extra analysis sections | Section 11: UNVERIFIED items carried into the run | Section 8: "Debt found while specifying" | Section 7: regression risks, exclusions and unchecked claims, all in prose | Low | L2 |
| S-010 | Traceability | Section 12: table from REQ to FR | Section 12: table from REQ to FR | No table; a "Maps to" line in each FR, plus the final gate table | Low | L2 |
| S-011 | Risk register | Section 9 table, 8 rows (risk, effect, mitigation) | Section 9 table, R-1 to R-10 | One prose paragraph ranking the highest, next and boundary risks | Low | L2 |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity | Level |
|---|-------|-------------------|-------------------|-------------------|----------|-------|
| C-001 | Committed evidence files and their names | `.dev/issues/1172/evidence/<YYYYMMDD>-real-traffic.md` (record and verdicts), `.dev/issues/1172/evidence/<YYYYMMDD>-evidence.json` (FR-021) and `.dev/issues/1172/live-run-guide.md` (runbook) | `.dev/issues/1172/evidence/real-traffic-record-<YYYYMMDD>.md` and `questions-extract-<YYYYMMDD>.json` (the `questions` group of the test-Run snapshots); no other new file | A "package" under `.dev/issues/1172/`: dated narrative, measurement table, identity ledger, the two verdicts, defect index and done record; no file names given | High | L2 |
| C-002 | Which ids are committed | Every evidence JSON value is "a count, an id, a UTC time, a flag or a link", in every group including `productionReads`; production ids are not excluded | Real-Run ids are kept out ("ids of real Runs stay out"): only counts and peaks for real Runs; test-Run ids go into the extract | An identity ledger "to support independent recounting"; does not say whether it covers only the test Run or ordinary traffic too | Medium | L3 |
| C-003 | Capture command and what happens to its output | `observe --once --questions --run <id> --snapshot <tmp>/cycle-<n>.json`, no `--width`, output not redirected; says the record text holds no question text | `observe --once --questions --run <id> --snapshot <private file> > /dev/null`; only the `questions` group is pulled out with `jq` | Keeps a "narrow projection of the snapshot's question identity fields"; saves no output that carries questions; treats the plain-text export as unsafe | High | L3 |
| C-004 | Who creates the test Run and makes the Orca writes | The agent opens a plain Orca terminal, runs `run-create` and sends; no owner go is required first | The owner gives a go in chat naming the Run, the burst sizes and the fresh message, and opens or confirms the terminal; the agent sends | "The owner creates a Run solely for this validation and uses an existing supported question sender"; the sender's interface is checked first | High | L3 |
| C-005 | Content of the synthetic messages, and the leak check | Every body is `Q1172-SYNTHETIC-CANARY`; `grep -rc` over committed files and comment drafts must return 0 | "Fixed neutral token plus a counter"; grep for the token, plus a `jq 'keys'` whitelist | No rule for the content of test messages; a field allowlist review before anything is published | Medium | L3 |
| C-006 | Reading ordinary (production) traffic | The owner runs the `--once` snapshot loop every 15 s for at least 60 minutes (extended to 120 if quiet) on the busiest Run, from that Run's terminal | Two `--once` reads at least 60 minutes apart, from the owner's terminal; the rate comes from bucketing `createdAt` | At least one read of an ordinary active Run inside a first 30-minute attended window; a person inspects a live worker row | High | L3 |
| C-007 | "Lost" on ordinary traffic | `lost: 0` when no read had `windowFull` true, otherwise "unknown, at least one full read"; no production "sent" figure | "Bounded, not measured": the owner's own `check --all` count is compared with the snapshot ids, plus `windowFull` | Sent and lost are "unknown" unless there is an independent count of ids from the sender's side | High | L3 |
| C-008 | Steady phase in the test Run | 20 questions, one every 30 s, while the loop runs | None; the only steady evidence is real traffic (E1) | At least 20 accepted questions, with a successful read between consecutive sends | Medium | L3 |
| C-009 | Burst design | One test Run: a control burst of 90, then 130, each between two reads | Bursts of 60, 100 and 130, each followed by one `--once` read; a fresh Run per burst preferred, otherwise one Run with the id sets taken burst by burst | 130 between two successful reads, then two drain reads (reads with no new sends); aims for two such bursts; the observer stays running | High | L3 |
| C-010 | Whether a slow burst still counts | If the sends take more than 15 s, "read only after all sends finish and say so"; the burst still counts | A `--once` read after the burst "models the worst case"; the send time is recorded and the burst still counts | "If 130 messages cannot fit between reads, report the achieved rate and mark the burst check incomplete" | High | L3 |
| C-011 | Counting loss in the test Run | Sent = `send` calls that exited 0; read = distinct ids across all snapshots; lost = sent minus read; ids are matched only if `send` prints them | S = the ids the sender got back; R = the snapshot ids; L = S minus R for each burst | S = accepted sends with confirmed ids; read = ids in both S and R; lost is counted after the drain reads; unresolved sends are counted separately; the key is (Run id, message id); sent = read + lost is enforced only for complete phases | High | L3 |
| C-012 | Fresh-question test | The agent reads (R0), sends, reads (R1), waits two intervals, reads again (R2), all with `--once`; the owner watches the interactive screen at the same time; optionally answers and reads once more (R3) | Three `--once` reads, plus a read-only `check --all ... --json` counted with `jq length`; a human look at the screen is optional | A person sees the question on the dashboard before and after a second successful read; before that, sender metadata and the source view confirm the question exists and is unanswered | High | L3 |
| C-013 | Which sweep counts as "one real sweep" | The scheduled run's `latest.json` if the cron job exists; otherwise one manual run using the guide's job line, with `--run` for each Run in the session | A manual `superclaude sweep run --root <this checkout>` into the default report folder, with a 10-minute limit; `sweep ledger` first if there is no ledger; falls back to a `--run` list | A scheduled sweep is required and a manual one cannot satisfy it; if there is no schedule, that is an operational blocker | High | L3 |
| C-014 | Privacy check before the sweep | None; the sweep output is gitignored and kept out of the record | None; "two local writes (ledger file, report folder) are not Orca writes" | The scheduled sweep step is blocked until a text-free route is shown, because sweep reports hold the text of questions waiting for an answer | High | L3 |
| C-015 | V-8 method | The method of the earlier 36-of-36 check (A's K-20) on the session's Runs; the sweep writes to the default `.dev/sweeps/` so the join is exercised live; records matched, observer-only and sweep-only counts and the bound flags | Four steps in order: a whole-host `observe --once --width 160 --snapshot`, `sweep ledger` if needed, `sweep run`, then a second `observe` that reads `latest.json`; also records ids of an unexpected form, the number of rows carrying `sweepLifecycle`, and `bound_reached` | Compares the exact id after `orca:` without normalising it; records matched, observer-only, sweep-only and conflicting ids, plus collection times; at least one shared id must join | Medium | L3 |
| C-016 | Breaking down "could not determine", and what to file | By field (session class or the worktree column), by rule (fallback or forced) and by the count of `NOTE_NO_CONTRACT`; a new issue only for a cause #954 does not cover | Three fields (session class, `removable`, `safe_to_close`); a four-row outcome table that includes "not reproduced" after #1207 and #1211 | By rule and by text-free reason category; session class and worktree column kept apart; checks that the observer shows the same class; files only a distinct failure that reproduces | Medium | L3 |
| C-017 | Where the sweep result is posted | A #706 comment with the V-8 counts, the sweep summary, the breakdown and a link to #954 | A #706 comment with the counts and a link to #954, plus a comment on #954 when the no-contract note reproduces | #706 links this session's V-8 and scheduled-sweep record and #954; #1172 links that comment | Medium | L2 |
| C-018 | Wording of the burst decision, and the owner's part | "file a fix issue", or "no repeat, accept" if the burst lost nothing; the owner confirms in chat and the agent records the confirmation line | "file a fix issue" or "accept, not reproduced", applied by rule; no owner confirmation step | "file a fix issue" for confirmed loss; with no loss, "no loss observed at the measured rates" plus an explicit owner decision to accept | High | L3 |
| C-019 | Content of the fix issue | The no-question-text rule; the measured production peak per interval | The no-question-text rule; the measured loss L, the real peak, and the longest possible gap between reads (60 s backoff, outages); notes the read cannot be paged today | The no-question-text rule; the fix must keep the observer read-only | Medium | L2 |
| C-020 | Telling the owner of #726 and #727 | One comment telling the owner of both; it also names the evidence file and runbook as input for 1.105 | One comment on #726 and one on #727 | A notice on both issues, linking the measurement, the decision and the fix issue | Low | L2 |
| C-021 | Verdict for the token and subtotal sub-claims | "Met by absence", with the grep command and its zero result | "Met by absence" for each sub-claim; names the grep plus the tests and goldens | "Not applicable, no such figure is presented on the checked live surfaces"; provisional until the live inspection is done | High | L3 |
| C-022 | Evidence for the elapsed-time verdict | "Met" if the live screen labels ages as ages and the guide sentence holds | "Met": ages appear at `view.py:282,296,1176,1299`, and a code search for progress, percent, ETA and remaining finds nothing presented as progress | A live check of the ledger, question view, linked detail, counts and ages; elapsed time may only be an age or a freshness measure | Medium | L3 |
| C-023 | Method for criterion (b) | A table of the register entries this run touches, each marked confirmed, still unverified or refuted, with the on-screen wording that marks each unsupported one | Goes through every row of `unverified-register.md:41-67` and the probe-only list, with three outcomes; an unconfirmed contract the screen does not mark is a gap | For each source contract the live view depends on: confirmed here, historical only, unsupported or UNVERIFIED; checks that partial reads are labelled; V-8 belongs to this criterion | Medium | L3 |
| C-024 | What a gap fix may change in the PR | Document fixes only; the PR touches only `.dev/issues/1172/` and `docs/user-guide/observer.md` | One documentation sentence or one test assertion, with no behaviour change; runs `make lint` and `uv run pytest tests/observe/ -q` | Prefers filing to fixing; the diff is evidence and documentation only | Medium | L3 |
| C-025 | Severity scale and bug-issue content | High, medium or low with a one-line reason; no definitions; each issue holds reproduction commands and counts | A proposed scale. High: a wrong figure shown as fact, a crash, any Orca write, question text found. Medium: a documented claim the screen does not back up, a misleading coverage label, a failed join on a live id form | High: a production safety violation or a disclosure. Medium: lost questions or a misleading reading that affects supervision. Each issue holds the revision, UTC time, expected and observed result, a regression expectation, and whether it was seen once or repeated | Medium | L3 |
| C-026 | How the dashboard is exercised | The owner uses the interactive screen for at least 15 minutes on a production Run and on the test Run, with five listed checks | `--once --width N` at 160, 116 and 80 columns, with and without `--questions`; interactive use is optional | A person watches the live dashboard throughout and inspects the ledger, question view and linked-session detail | High | L2 |
| C-027 | #1171 | Posts on #1171 the list of items it can now tick | The done record says what #1171 can tick; no comment on #1171 | #1171 ticks only from linked, completed evidence; no post specified | Low | L2 |
| C-028 | What is handed to #727 for release 1.105 | The #727 comment names the committed evidence file and runbook as 1.105 input | The record lists each step a test could replace, as input for #727 | The done record says those tests stay with #727 | Low | L2 |
| C-029 | Scaffolding for later reuse | An evidence JSON with `schemaVersion: 1` and fixed groups; a runbook with named parameters, shaped like `.dev/issues/409/live-test-guide.md` | "No new script is committed"; reuses the existing snapshot | None | Medium | L2 |
| C-030 | Interruptions and completeness | Each phase writes its counts before the next starts; a cut phase is rerun whole, never stitched | Each step gets PASS, FAIL, SKIPPED or SOURCE UNAVAILABLE (from `source.status`); a partial run is committed as partial | Every table carries a completeness status and reason; an observer restart starts a new retention epoch; a partial attempt is kept and the rerun is recorded as a separate phase | Medium | L3 |
| C-031 | Load limits | None stated (about 241 sends implied) | At most 300 synthetic messages; one observer process at a time | Keeps controlled sends below the 1,000-record retention bound | Low | L3 |
| C-032 | Record of Orca writes | A log of the full command line of every write in the temp folder; the record quotes the number of writes and their verbs | The record header quotes the owner's go; no other Run id appears in any write command | An action ledger that separates source reads, local evidence writes, issue writes and test-Run writes; an unexpected production write stops the session | Medium | L3 |
| C-033 | How the PR is opened, and the done status | The done record says nothing from #727 was built | The PR is opened with `/sc:pr-submit --monitor 3`; the done section has four statements | The done record says completed, completed with filed defects, or blocked | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact | Level |
|---|-------------------|-------------------|-------------------|-------------------|--------|-------|
| X-001 | Does the record text that `observe --once --questions` prints (no `--width`) carry question text? | "Evidence capture therefore uses `--once --questions --run <id> --snapshot <file>` without `--width` (record text, no question text)"; K-8: "never in the record or snapshot" | "the plain-text record holds one `id \| text` line per question (`export.py:110-118` ...)", so the output goes to `/dev/null` | "Do not assume plain-text export is safe for arbitrary subjects: S12 shows that subject text is included" | High | L3 |
| X-002 | Has the way of feeding questions into a test Run already been tested? | K-23: "The only tested way to feed questions to a Run the reader holds: `run-create` in the reading terminal, then `send --to run:<id>` with `--type question`"; FR-003: "`run-create` binds the Run to the calling terminal" | Lists as UNVERIFIED: U1 "`send --type question --to run:<id>` is accepted into a throwaway Run" and U3 "whether `run-create` binds the terminal" | "Verify that sender's current interface ... Do not assume that a verb named ask produces the required message type" (this is about `ask`, not `send`) | Medium | L3 |
| X-003 | What satisfies "one real sweep" | "the scheduled run's `latest.json` if the job exists, else one manual run" | "Manual. 'One real sweep' is one `superclaude sweep run`"; the conflict in the issue text is put to the owner (R-8) | "A manual sweep may assist diagnosis but cannot satisfy the binding scheduled-sweep clause"; no schedule is a blocker | High | L3 |
| X-004 | Verdict wording for the token and subtotal sub-claims | "'Met by absence' ... and not a gap"; "'Not applicable' reads as unchecked" | "'Met by absence', stated per sub-claim. It is not a gap"; "'Not applicable' hides the fact that the claim was checked" | "Write: not applicable ... Do not write met by absence, because absence does not test correct presentation of a future figure" | High | L3 |
| X-005 | Can loss on ordinary traffic be reported as a number? | "'lost': 0 when no read had `windowFull` true, otherwise 'unknown, at least one full read'" | "'Lost' there is bounded, not measured" | "require an independent sender-side identity count before claiming sent or lost; otherwise label those values unknown" | High | L3 |
| X-006 | Is a person's own observation part of the acceptance for the fresh question? | The owner "confirms the question showed before and after a read" (FR-007, required) | "The one judgement that needs a human eye ... is optional and not part of any acceptance check" | "An automated helper ... cannot replace the person's visual observation"; acceptance needs a witnessed yes or no | High | L3 |
| X-007 | Does a burst still count if the sends take longer than one interval? | "if over 15 s, read only after all sends finish and say so" (it counts) | R-4: "Method is a post-burst `--once` read, which models the worst case" (it counts) | "If 130 messages cannot fit between reads ... mark the burst check incomplete" | High | L3 |
| X-008 | Must one observer process keep running across the burst and fresh-question reads? | Separate `--once` processes; the agent keeps the union of snapshot ids itself | "`--once` has no retention across processes ... this test is about Orca not consuming, not about the observer store" | "Keep the observer running so retained identities remain available"; a restart starts a new retention epoch | Medium | L3 |
| X-009 | How many bursts are needed | "One over-cap burst plus one under-cap control is enough ... more bursts add cost, not information" | Three bursts (60, 100, 130); "One over-cap burst (130) is enough to trigger the iteration-4 rule" | "Target two such bursts" of 130; "The second burst checks repeatability" | Medium | L3 |
| X-010 | The decision when no burst loses anything | "no repeat, accept", with the owner's confirmation line recorded | "If no over-cap burst loses ids, record 'accept, not reproduced'" (by rule, no owner step) | "obtain an explicit owner decision to accept the bounded behavior" | Medium | L3 |
| X-011 | May the PR change a test file? | NFR-007: "The pull request changes only `.dev/issues/1172/` and, if a document gap is fixed, `docs/user-guide/observer.md`" | FR-011: "if the fix is one documentation sentence or one test assertion ... make it in this branch" | NFR-004: "the deliverable diff is evidence and documentation only" | Medium | L3 |
| X-012 | Is running the sweep safe under the no-question-text rule? | No gate. NFR-001 says no "kept temp file holds question text", yet the sweep's `latest.json` stays in `.dev/sweeps/` | No gate; sweep writes are "not Orca writes; the report folder is gitignored" | "sweep reports can contain open-ask and blocked-question text (S21) ... If it cannot be established, block the scheduled-sweep step" | High | L3 |
| X-013 | How many notices go to #726 and #727 | "Post one comment telling the owner of #726 and #727" | "post one comment on #726 and one on #727" | "linking the measurement, decision and fix issue on both issues" | Low | L2 |
| X-014 | Who makes the Orca writes into the test Run | FR-002, actor A: the agent opens the terminal and runs `run-create` and `send` | The owner gives a go first and opens or confirms the terminal; the agent sends | "The owner creates a Run ... and uses an existing supported question sender" | Medium | L3 |

What the code says about the contradictions:

- **X-001: the code backs B and C on the subject.**
  - `export.py:110-111` writes `f"{q.qid} | {q.text}"` into the record.
  - `view.py:1164` builds `text` from the age, the question subject and a reason.
  - The payload question (`ask`) goes only into `screen_text` (`view.py:1169`). The `--questions` help (`commands.py:509-513`) says the payload text is not written to the record or the snapshot.
  - So A is right about the payload text, but wrong to call the record text free of question text: every record line carries the question subject. Only the snapshot's `questions` group carries neither (`export.py:167-189`).
  - `run_once` prints the record whenever `--width` is not set (`commands.py:273-279`).
- **X-002: the records back A.** `t17-sample.md:15,19-20` records that `run-create` "creates and binds the Run", and that 5 `send --to run:<id>` messages with `--type question` were read back as question rows on 2026-11-11. B's U1 and U3 therefore already have a dated answer. The only open part is whether one run from 2026-11-11 still holds on today's host.
- **X-012: the code backs C's fact.** `report.py:8-11` says the JSON key `asks` holds `question` "(sanitized, never cut)", and `report.py:450` puts `blocked_question` into the Markdown report. Whether that should block this work is a policy call, not a code fact.
- **X-005: the code limits A's claim.** `questions.py:22` says a read of exactly 100 rows "may have lost older ones", so `windowFull` false rules out truncation within one read. It does not rule out two other ways to lose a question:
  - the read consuming questions, which is UNVERIFIED in all three variants;
  - more than 100 questions arriving between two reads, which the very next read would show as `windowFull`, but which a missed read hides.

  A's "lost: 0" therefore also depends on reads not consuming questions and on no read being missed.

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | A fixed canary body, `Q1172-SYNTHETIC-CANARY`, and a grep over committed files and comment drafts that must find nothing, as the leak check | Medium |
| U-002 | A | An evidence JSON with `schemaVersion: 1` and a closed key list, plus a runbook with named parameters (`.dev/issues/1172/live-run-guide.md`) that v0.4 and #727 release 1.105 can reuse | Medium |
| U-003 | A | FR-003: the test terminal must not be the agent's own or any coordinator's terminal, because `run-create` binds the terminal it runs in; the test-Run steps stop if no separate terminal can be opened | High |
| U-004 | A | Ordering guard: the production loop starts only after the fresh-question test passes; an id that vanishes while the Run holds fewer than 100 questions is filed as a high bug ("`check --all` consumes") | High |
| U-005 | A | A 90-message control burst, to tell window-cap loss apart from other loss (PR #586 had 26 losses nobody could attribute) | Medium |
| U-006 | A | The preflight records `orca --version`, `superclaude --version`, the host, the SHA, and only those `crontab -l` lines that name `superclaude` | Low |
| U-007 | B | The output of every questions read goes to `/dev/null`, based on `export.py:110-118` (the code confirms this, see X-001) | High |
| U-008 | B | A 100-message burst that shows `windowFull` firing with nothing lost, recorded as a known false alarm | Medium |
| U-009 | B | Rate and peak per 15 s worked out by bucketing `createdAt` from one read, so the rate needs no long watch | Medium |
| U-010 | B | The fix issue gives the longest possible gap between reads (60 s backoff, longer during outages) and notes that the read cannot be paged today | Medium |
| U-011 | B | Keeps the three "could not determine" fields apart (session class, `removable`, `safe_to_close`), with a four-row outcome table that includes "not reproduced" after #1207 and #1211 | Medium |
| U-012 | B | An owner go in chat, naming the throwaway Run, the burst sizes and the fresh message, before any Orca write | Medium |
| U-013 | B | Dashboard captures at 160, 116 and 80 columns with `--once --width N` | Low |
| U-014 | B | A table of debt found while specifying: the moved guide line, one phrase used for three fields, no test pinning the absence, the `windowFull` false alarm, the subject in the record | Low |
| U-015 | B | A load cap of 300 synthetic messages, and one observer process at a time | Low |
| U-016 | C | A privacy gate: the sweep's JSON `asks` key and its Markdown report hold question text (the code confirms this, see X-012), so the sweep step is blocked until a text-free route is shown | High |
| U-017 | C | An "unresolved" category for sends, and sent = read + lost enforced only for complete phases, keyed by (Run id, message id) | High |
| U-018 | C | An observer restart starts a new retention epoch; every table carries a completeness status and reason | Medium |
| U-019 | C | A three-way done status (completed, completed with filed defects, blocked); a filed blocker never stands in for a missing measurement | Medium |
| U-020 | C | V-8 without normalising ids; conflicting ids, collection-time skew and differences in Run scope are recorded before an unmatched join is interpreted | Medium |
| U-021 | C | The fix must keep the observer read-only; each defect issue carries a regression expectation and says whether the defect was seen once or repeated | Low |

## Shared Assumptions

How each precondition is classified:

- **STATED:** at least one variant states it, or marks it UNVERIFIED and plans a check.
- **UNSTATED:** no variant states it, although all three depend on it.
- **CONTRADICTED:** the code or another source contradicts it.

| # | Point all three agree on | Precondition | Classification | Level |
|---|---|---|---|---|
| A-001 | Bursts and the fresh question go only into a test Run created for this work | a. A question-type message can be put into a test Run from a terminal that is not a production one | STATED (A K-23; B U1; C D2) | L3 |
| | | b. When a Run holds more than 100 questions, Orca's read returns the newest 100 and drops the oldest. The read command passes no `--limit` (`adapter.py:32`); only the code comment at `questions.py:22` ("may have lost older ones") points this way | UNSTATED | L3 |
| | | c. The test Run and its messages, left in Orca afterwards, do not disturb production views (worker list, sweep rows, coordinator inbox), and the Run needs no cleanup or closing | UNSTATED | L3 |
| A-002 | Reads of ordinary traffic come from a terminal that already holds that Run (other terminals are fenced off) | a. A terminal that does not hold the Run is refused (`consumer_fenced`) | STATED (all) | L3 |
| | | b. The owner can run observer reads again and again in the production coordinator's terminal without disturbing the coordinator session there (A: every 15 s for 60 minutes or more; B: two reads; C: a 30-minute window) | UNSTATED | L3 |
| | | c. `check --all` does not consume questions when run from the Run's own terminal | STATED (A K-22 and FR-008; B FR-005; C FR-004; all as UNVERIFIED, to be tested) | L3 |
| A-003 | Committed and posted evidence holds counts and ids, never question text | a. The snapshot's `questions` group holds no subject or body | STATED; the code confirms it (`export.py:167-189`) | L3 |
| | | b. Run ids, message ids, the host name and crontab lines can be published in the repository and in issue comments. No variant considers whether the repository is public | UNSTATED | L3 |
| | | c. The observer's default output (the record text) holds no question text. The seed brief says "The snapshot and exported record never hold question text", and A relies on it | CONTRADICTED: `export.py:110-111` and `view.py:1164` put the subject in each record line; B and C say so too (see X-001) | L3 |
| A-004 | Burst loss comes from one read capped at 100 rows with no paging; the fix is filed, not built | a. One question call per read, no paging | STATED; the code confirms it (A K-3; B FR-008) | L2 |
| | | b. The PR #586 loss may not reproduce on today's Orca | STATED (B U7; C "No original historical loss figure ... is presumed reproducible") | L3 |
| | | c. The command-line tool can send more than 100 messages inside one 15 s interval | STATED as a risk (A's risk table; B R-4; C D2) | L3 |
| A-005 | V-8 and one sweep run in the same session and are posted on #706, with #954 linked | a. The current state of #954 is unknown and is read before linking | STATED (all) | L2 |
| | | b. Sweep output stays in the gitignored `.dev/sweeps/` and is not committed | STATED (A section 7; B FR-007; C section 6) | L2 |
| | | c. The sweep has a source of Runs (a ledger or an explicit `--run` list) | STATED (A OQ 4; B FR-012) | L3 |
| | | d. The observer and the sweep use the same checkout's `.dev/sweeps/`, so the join sees the new `latest.json` | STATED (A FR-014; B FR-012; C D4 "which checkout it targets") | L3 |
| A-006 | Each high or medium finding becomes its own issue on `IronbellyOrg/IronClaude`; release 1.105 stays with #727 | a. The GitHub writes in this plan need no owner approval one by one, beyond approval of the plan itself. They are comments on #1172, #706, #726 and #727, comments on #1171 or #954 depending on the variant, and new issues. B gates only Orca writes; C makes the owner accountable but sets no gate on GitHub writes | UNSTATED | L3 |
| | | b. #727 accepts the 1.105 handoff without a separate tracking issue | STATED (A OQ 5; B OQ-5; C D5) | L2 |
| | | c. Every GitHub write names the fork explicitly | STATED (A NFR-004; B NFR-004; C FR-009) | L3 |
| A-007 | "Could not determine" must be split between the session class and the worktree-removal column | a. The seed brief's pointer `classify.py:593-613` is the worktree column, not the session class | STATED (A K-15 correction; B FR-013; C S19) | L3 |
| | | b. The output of the original 201-of-201 run is not available, so the analysis uses a new sweep | STATED (A section 11; B FR-013 "not reproduced" row; C section 7) | L3 |
| A-008 | The evidence names a code revision (worktree SHA or `git rev-parse HEAD`) and the observer version | a. The `superclaude` that runs in the owner's production coordinator terminal is this checkout's code (8ba750f63), not another installed copy or checkout. That terminal sits outside this worktree, and no variant says how the same code is guaranteed there | UNSTATED | L2 |
| | | b. Tool versions are recorded for each step | STATED (A FR-001; B FR-007; C FR-001) | L2 |
| A-009 | Loss is counted by message id, never by text or row count | a. The sender shows each new message's id, so the sent ids are known | STATED as UNVERIFIED (A section 11; B U11; C FR-002 "unresolved") | L3 |
| | | b. `message.id` is unique and stable within a Run | STATED (A K-22; B FR-010; `t17-sample.md:33-34` shows it for 5 messages) | L3 |
| | | c. The 100-row cap applies after the server filters for `--types question` | STATED (B FR-010, as an item to confirm; `t17-sample.md:32` shows the filter runs on the server) | L3 |

Points promoted as [SHARED-ASSUMPTION] (UNSTATED in all three variants):

1. [SHARED-ASSUMPTION] A-001.b: when a Run holds more than 100 questions, Orca's read keeps the newest 100 and drops the oldest. Every expected burst result depends on this:
   - A's control burst of 90, sent into a Run that already holds about 21 questions;
   - B's expected loss of 30 in the 130 burst;
   - C's two bursts of 130 into one Run.

   So does every fresh-question check in a Run close to 100 rows. If Orca returned the oldest 100 instead, the fresh question would be the one dropped.
2. [SHARED-ASSUMPTION] A-001.c: the test Run left in Orca does not add noise to production worker lists, sweeps or coordinator inboxes, and needs no closing or cleanup step.
3. [SHARED-ASSUMPTION] A-002.b: the owner can run observer reads again and again in a production coordinator's terminal (the one that already holds the Run) without disturbing the live coordinator session in it.
4. [SHARED-ASSUMPTION] A-003.b: Run ids, message ids, the host name and crontab lines are safe to commit and to post in issue comments, whether or not the repository is public.
5. [SHARED-ASSUMPTION] A-006.a: the GitHub writes in this plan need no owner approval one by one. They are comments on #1172, #706, #726, #727, #1171 or #954, and new issues.
6. [SHARED-ASSUMPTION] A-008.a: the observer that runs in the production coordinator's terminal is the same code revision that the record names.

Flagged as CONTRADICTED: A-003.c. The record text the observer prints (`--once` without `--width`) carries each question's subject (`export.py:110-111`, `view.py:1164`). The seed brief's line "The snapshot and exported record never hold question text" holds only for the payload text. Variant A's capture method depends on the wider claim.

## Summary

- Total structural differences: 11 (S-001 to S-011; the highest are Medium: S-002, S-004, S-006, S-008)
- Total content differences: 33 (C-001 to C-033)
- Total contradictions: 14 (X-001 to X-014)
- Total unique contributions: 21 (U-001 to U-021; A has 6, B has 9, C has 6)
- Total shared-assumption points: 9 (A-001 to A-009), on 26 preconditions: 19 STATED, 6 UNSTATED (all promoted as [SHARED-ASSUMPTION]), 1 CONTRADICTED (A-003.c)
- Highest-severity items:
  - Content (High): C-001, C-003, C-004, C-006, C-007, C-009, C-010, C-011, C-012, C-013, C-014, C-018, C-021, C-026
  - Contradictions (High): X-001, X-003, X-004, X-005, X-006, X-007, X-012
  - Unique contributions (High): U-003, U-004, U-007, U-016, U-017
  - Contradicted assumption: A-003.c
- Items that change what the implementer does, grouped by the orchestrator's focus list:
  - Where the evidence is stored and committed: C-001, C-002, C-029, X-011, A-003.b
  - How the fresh-question test writes to Orca, and into which Run: C-004, C-012, X-002, X-006, X-008, X-014, U-003, U-004, A-001.b
  - How bursts are produced and measured: C-009, C-010, C-011, X-007, X-009, U-005, U-008, A-001.b
  - What counts as loss: C-007, C-011, X-005, U-017
  - How the sweep is run and recorded on #706: C-013, C-014, C-015, C-016, C-017, X-003, X-012, U-016
  - Wording of the verdicts and the decision: C-021, C-022, C-023, X-004, X-010, C-018
  - What is filed as a bug: C-016, C-019, C-025, X-011
- Rulings the code backs:
  - X-001 favours B and C: the record text carries question subjects.
  - X-002 favours A: the way of feeding questions into a test Run was tested on 2026-11-11.
  - X-012: the fact favours C (the sweep stores the text of questions waiting for an answer); whether that blocks this work is a policy call.
